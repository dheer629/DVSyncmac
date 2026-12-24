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
case $u in alpha) db=london;; bravo) db=oslo;; charlie) db=berlin;; delta) db=dublin;; *) db=lab;; esac
  printf 'site=%s\nrole=production\ndb_host=%s-pg-01.prod.local\ntls_min_version=1.3\nmax_sessions=200\norder_sync=running\nretention_days=30\n' "$(echo "$u" | tr a-z A-Z)" "$db" > "/home/$u/prod/app.conf"
done
sed -i '' -e 's/tls_min_version=1.3/tls_min_version=1.2/' -e 's/role=production/role=preprod/' /home/charlie/prod/app.conf
sed -i '' -e 's/role=production/role=standby/' -e 's/order_sync=running/order_sync=stopped/' -e 's/max_sessions=200/max_sessions=50/' /home/delta/prod/app.conf
openssl req -x509 -newkey rsa:2048 -nodes -days 10 -subj "/CN=prod-ingress-alpha.example.net" -keyout /home/opsuser/certs/prod-ingress.key -out /home/opsuser/certs/prod-ingress.crt 2>/dev/null
openssl req -x509 -newkey rsa:2048 -nodes -days 400 -subj "/CN=grafana-charlie.example.net" -keyout /home/opsuser/certs/grafana.key -out /home/opsuser/certs/grafana.crt 2>/dev/null
tail -n 4000 /var/log/install.log > /home/opsuser/logs/install.log         # a real macOS log
for u in opsuser alpha bravo charlie delta; do
  chown -R "$u:$u" "/home/$u"
  # the test runner prepares and checks files on the host side; both accounts may change everything here
  chmod -R +a "everyone allow list,add_file,search,add_subdirectory,delete_child,delete,read,write,append,execute,readattr,writeattr,readextattr,writeextattr,readsecurity,file_inherit,directory_inherit" "/home/$u"
done
# 2225: keys only, like an EC2 server. Its client keys are made here by PuTTYgen (brew install putty).
C=/etc/ssh/e2e/client; mkdir -p "$C"
sysadminctl -addUser ec2-user -password "$(openssl rand -base64 18)" -home /home/ec2-user -shell /bin/bash 2>&1 | tail -1
dseditgroup -o edit -a ec2-user -t user com.apple.access_ssh; mkdir -p /home/ec2-user/.ssh
ssh-keygen -q -t rsa -b 2048 -m PEM -N '' -C ec2-keypair -f "$C/ec2-keypair.pem"; mv "$C/ec2-keypair.pem.pub" "$C/ec2-keypair.pub"
AK=/home/ec2-user/.ssh/authorized_keys; cat "$C/ec2-keypair.pub" > "$AK"
if command -v puttygen >/dev/null; then
  printf 'Ec2-Passphr4se\n' > "$C/.pass"
  puttygen -q -t ed25519 -C ec2-ed25519 -o "$C/ec2-ed25519.ppk" --new-passphrase /dev/null
  puttygen -q -t rsa -b 2048 -C ec2-rsa-v2 -o "$C/ec2-rsa-v2.ppk" --ppk-param version=2 --new-passphrase /dev/null
  puttygen -q -t ed25519 -C ec2-protected -o "$C/ec2-protected.ppk" --new-passphrase "$C/.pass"
  for k in ec2-ed25519 ec2-rsa-v2; do puttygen "$C/$k.ppk" -L >> "$AK"; done
  puttygen "$C/ec2-protected.ppk" -L --old-passphrase "$C/.pass" >> "$AK"
else                                                       # Homebrew has no ready-made putty for this Mac: PuTTYgen keys from the fixtures
  F="$(dirname "$0")/../fixtures/ppk"; echo 'correct horse' > "$C/.pass"
  cp "$F/ed25519-v3.ppk" "$C/ec2-ed25519.ppk"; cp "$F/rsa-v2.ppk" "$C/ec2-rsa-v2.ppk"; cp "$F/ed25519-v3-enc.ppk" "$C/ec2-protected.ppk"
  cat "$F/authorized_keys" >> "$AK"
fi
chown -R ec2-user:staff /home/ec2-user; chmod 755 /home/ec2-user; chmod 700 /home/ec2-user/.ssh; chmod 600 "$AK"; chmod 755 "$C"; chmod 644 "$C"/* "$C/.pass"
mkdir -p /etc/ssh/e2e && rm -f /etc/ssh/e2e/hk* && ssh-keygen -q -t ed25519 -N '' -f /etc/ssh/e2e/hk
install -m 644 "$(dirname "$0")/../fixtures/ppk/authorized_keys" /etc/ssh/e2e/ppk_keys
for p in 2222 2223 2224 2225 2226; do
  { echo "Port $p"; echo "ListenAddress 127.0.0.1"; echo "HostKey /etc/ssh/e2e/hk"; echo "UsePAM yes"; echo "AcceptEnv LANG LC_* DVS_*"; echo "X11Forwarding yes"; [ -x /opt/X11/bin/xauth ] && echo "XAuthLocation /opt/X11/bin/xauth"; [ $p = 2226 ] && echo "GatewayPorts clientspecified"; echo "AuthorizedKeysFile .ssh/authorized_keys /etc/ssh/e2e/ppk_keys"; echo "PermitRootLogin no"
    if [ $p = 2225 ]; then printf 'PasswordAuthentication no\nKbdInteractiveAuthentication no\nAuthenticationMethods publickey\nAllowUsers ec2-user\n'
    else printf 'PasswordAuthentication yes\nKbdInteractiveAuthentication yes\n'; fi
    echo "MaxStartups 200"; echo "PerSourcePenalties no"; echo "PidFile /var/run/sshd_$p.pid"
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
echo "sshd 2222, 2223 (no forwarding), 2224 (no SFTP), 2225 (keys only), 2226 (client-chosen remote forward address) running"
