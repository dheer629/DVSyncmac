#!/bin/bash
# Real OpenSSH test hosts on a Mac, for tests/mac/native_e2e.py. CI only: it creates local user accounts. Run with sudo.
# 2222: normal   2223: forwarding refused   2224: no SFTP subsystem (Transfer must fall back to SCP)
set -euo pipefail
[ "$(uname -s)" = Darwin ] && [ -n "${CI:-}" ] || { echo "CI Macs only"; exit 1; }
PW='E2e-Passw0rd!'
# The suites use /home/<user>, as on a Linux host. macOS reserves /home for the automounter: hand it back.
sed -i '' '/^\/home/d' /etc/auto_master && automount -vc >/dev/null 2>&1 || true
mkdir -p /System/Volumes/Data/home && ls -ld /home/
for u in opsuser alpha bravo charlie delta; do
  id "$u" >/dev/null 2>&1 || sysadminctl -addUser "$u" -password "$PW" -home "/home/$u" -shell /bin/bash 2>&1 | tail -1
  dseditgroup -o create "$u" 2>/dev/null || true
  dseditgroup -o edit -a "$u" -t user com.apple.access_ssh       # macOS "Remote Login: allow access for"
  mkdir -p "/home/$u/logs" "/home/$u/prod" "/home/$u/uploads" "/home/$u/certs"
  printf 'export LANG=en_US.UTF-8 PS1="\\u@mac:\\W\\$ "\nexport BASH_SILENCE_DEPRECATION_WARNING=1 PATH="/usr/local/bin:/opt/homebrew/bin:$PATH"\n' > "/home/$u/.bash_profile"
  cp "/home/$u/.bash_profile" "/home/$u/.bashrc"
  printf 'site=%s\nrole=production\ndb_host=%s9-pg-01.prod.local\ntls_min_version=1.3\nmax_sftp_sessions=200\nfile_mediation=running\nretention_days=30\n' "$(echo "$u" | tr a-z A-Z)" "$u" > "/home/$u/prod/app.conf"
done
sed -i '' -e 's/tls_min_version=1.3/tls_min_version=1.2/' -e 's/role=production/role=preprod/' /home/charlie/prod/app.conf
sed -i '' -e 's/role=production/role=geo-redundant/' -e 's/file_mediation=running/file_mediation=stopped/' -e 's/max_sftp_sessions=200/max_sftp_sessions=50/' /home/delta/prod/app.conf
openssl req -x509 -newkey rsa:2048 -nodes -days 10 -subj "/CN=prod-ingress-alpha.example.net" -keyout /home/opsuser/certs/prod-ingress.key -out /home/opsuser/certs/prod-ingress.crt 2>/dev/null
openssl req -x509 -newkey rsa:2048 -nodes -days 400 -subj "/CN=grafana-charlie.example.net" -keyout /home/opsuser/certs/grafana.key -out /home/opsuser/certs/grafana.crt 2>/dev/null
tail -n 4000 /var/log/install.log > /home/opsuser/logs/install.log         # a real macOS log
for u in opsuser alpha bravo charlie delta; do
  chown -R "$u:$u" "/home/$u"
  # the test runner prepares and checks files on the host side; both accounts may change everything here
  chmod -R +a "everyone allow list,add_file,search,add_subdirectory,delete_child,delete,read,write,append,execute,readattr,writeattr,readextattr,writeextattr,readsecurity,file_inherit,directory_inherit" "/home/$u"
done
mkdir -p /etc/ssh/e2e && rm -f /etc/ssh/e2e/hk* && ssh-keygen -q -t ed25519 -N '' -f /etc/ssh/e2e/hk
install -m 644 "$(dirname "$0")/../fixtures/ppk/authorized_keys" /etc/ssh/e2e/ppk_keys
for p in 2222 2223 2224; do
  { echo "Port $p"; echo "ListenAddress 127.0.0.1"; echo "HostKey /etc/ssh/e2e/hk"; echo "UsePAM yes"; echo "AuthorizedKeysFile .ssh/authorized_keys /etc/ssh/e2e/ppk_keys"; echo "PasswordAuthentication yes"; echo "PermitRootLogin no"
    echo "KbdInteractiveAuthentication yes"; echo "MaxStartups 200"; echo "PerSourcePenalties no"; echo "PidFile /var/run/sshd_$p.pid"
    [ $p = 2223 ] && echo "AllowTcpForwarding no" || echo "AllowTcpForwarding yes"
    [ $p = 2224 ] || echo "Subsystem sftp internal-sftp"; } > /etc/ssh/e2e/$p.conf
  /usr/sbin/sshd -t -f /etc/ssh/e2e/$p.conf && /usr/sbin/sshd -f /etc/ssh/e2e/$p.conf
done

sleep 1
ssh-keyscan -T 5 -p 2222 127.0.0.1 2>&1 | head -3
cat > /tmp/ask.sh <<'A'
#!/bin/sh
echo 'E2e-Passw0rd!'
A
chmod 755 /tmp/ask.sh
if ! SSH_ASKPASS=/tmp/ask.sh SSH_ASKPASS_REQUIRE=force ssh -v -p 2222 -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -o PreferredAuthentications=password,keyboard-interactive opsuser@127.0.0.1 'echo login-ok; sw_vers' > /tmp/try.out 2>&1; then
  tail -30 /tmp/try.out; log show --last 1m --style compact --predicate 'process CONTAINS "sshd"' | tail -40
  echo "--- debug server"; /usr/sbin/sshd -ddd -p 2299 -f /etc/ssh/e2e/2222.conf > /tmp/dbg.out 2>&1 & sleep 1
  ssh-keyscan -T 5 -p 2299 127.0.0.1 >/dev/null 2>&1; sleep 1; tail -40 /tmp/dbg.out; exit 1
fi
grep login-ok /tmp/try.out
echo "sshd 2222, 2223 (no forwarding), 2224 (no SFTP) running"
