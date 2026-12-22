#!/bin/bash
# Real OpenSSH test host for the DVSynq E2E suite (Linux, run as root).
# Port 2222: normal sshd (AllowTcpForwarding yes). Port 2223: hardened sshd (AllowTcpForwarding no).
# Port 2224: no SFTP subsystem (DVSynq Transfer must fall back to SCP).
set -euo pipefail
id opsuser >/dev/null 2>&1 || useradd -m -s /bin/bash opsuser
echo 'opsuser:E2e-Passw0rd!' | chpasswd
mkdir -p /run/sshd /etc/ssh/e2e /home/opsuser/logs /home/opsuser/uploads
test -f /etc/ssh/ssh_host_ed25519_key || ssh-keygen -A
install -m 644 "$(dirname "$0")/../fixtures/ppk/authorized_keys" /etc/ssh/e2e/ppk_keys
cat > /etc/ssh/e2e/sshd_2222.conf <<'CONF'
Port 2222
ListenAddress 127.0.0.1
PasswordAuthentication yes
KbdInteractiveAuthentication yes
PermitRootLogin no
AllowTcpForwarding yes
GatewayPorts no
UsePAM yes
AuthorizedKeysFile .ssh/authorized_keys /etc/ssh/e2e/ppk_keys
PidFile /run/sshd_2222.pid
Subsystem sftp internal-sftp
CONF
sed -e 's/^Port 2222/Port 2223/' -e 's/^AllowTcpForwarding yes/AllowTcpForwarding no/' -e 's#/run/sshd_2222.pid#/run/sshd_2223.pid#' \
  /etc/ssh/e2e/sshd_2222.conf > /etc/ssh/e2e/sshd_2223.conf
sed -e 's/^Port 2222/Port 2224/' -e 's#/run/sshd_2222.pid#/run/sshd_2224.pid#' -e '/^Subsystem sftp/d' \
  /etc/ssh/e2e/sshd_2222.conf > /etc/ssh/e2e/sshd_2224.conf
/usr/sbin/sshd -t -f /etc/ssh/e2e/sshd_2222.conf
/usr/sbin/sshd -t -f /etc/ssh/e2e/sshd_2223.conf
/usr/sbin/sshd -t -f /etc/ssh/e2e/sshd_2224.conf
pkill -f 'sshd -f /etc/ssh/e2e/' || true
/usr/sbin/sshd -f /etc/ssh/e2e/sshd_2222.conf
/usr/sbin/sshd -f /etc/ssh/e2e/sshd_2223.conf
/usr/sbin/sshd -f /etc/ssh/e2e/sshd_2224.conf
command -v scp >/dev/null || { echo "scp binary missing on the test host"; exit 1; }
# real system logs available on this host + an application log
cp /var/log/dpkg.log /home/opsuser/logs/dpkg.log 2>/dev/null || true
cp /var/log/apt/history.log /home/opsuser/logs/apt-history.log 2>/dev/null || true
chown -R opsuser:opsuser /home/opsuser
# TLS certificates for "find certificates expiring in 30 days" (one expiring in 10 days, one in 400 days)
mkdir -p /home/opsuser/certs
openssl req -x509 -newkey rsa:2048 -nodes -days 10 -subj "/CN=prod-ingress-alpha.example.net" \
  -keyout /home/opsuser/certs/prod-ingress.key -out /home/opsuser/certs/prod-ingress.crt 2>/dev/null
openssl req -x509 -newkey rsa:2048 -nodes -days 400 -subj "/CN=grafana-charlie.example.net" \
  -keyout /home/opsuser/certs/grafana.key -out /home/opsuser/certs/grafana.crt 2>/dev/null
chown -R opsuser:opsuser /home/opsuser
# four PROD "sites" (one account each) with deliberately different app configs - for "compare configuration across all four sites"
for site in alpha bravo charlie delta; do
  id "$site" >/dev/null 2>&1 || useradd -m -s /bin/bash "$site"
  echo "$site:E2e-Passw0rd!" | chpasswd
  mkdir -p "/home/$site/prod"
done
cat > /home/alpha/prod/app.conf <<'C'
site=ALPHA
role=production
db_host=alpha9-pg-01.prod.local
tls_min_version=1.3
max_sftp_sessions=200
file_mediation=running
retention_days=30
C
sed -e 's/site=ALPHA/site=BRAVO/' -e 's/alpha9-pg-01/bravo9-pg-01/' /home/alpha/prod/app.conf > /home/bravo/prod/app.conf
sed -e 's/site=ALPHA/site=CHARLIE/' -e 's/alpha9-pg-01/charlie9-pg-01/' -e 's/tls_min_version=1.3/tls_min_version=1.2/' -e 's/role=production/role=preprod/' /home/alpha/prod/app.conf > /home/charlie/prod/app.conf
sed -e 's/site=ALPHA/site=DELTA/' -e 's/alpha9-pg-01/delta9-pg-01/' -e 's/role=production/role=geo-redundant/' -e 's/file_mediation=running/file_mediation=stopped/' -e 's/max_sftp_sessions=200/max_sftp_sessions=50/' /home/alpha/prod/app.conf > /home/delta/prod/app.conf
for site in alpha bravo charlie delta; do chown -R "$site:$site" "/home/$site"; done
echo "sshd 2222 (forwarding yes), 2223 (forwarding no), 2224 (no SFTP subsystem) running"
