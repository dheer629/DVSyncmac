#!/bin/bash
# Real OpenSSH test hosts on a Mac, for tests/mac/native_e2e.py. CI only: it creates local user accounts. Run with sudo.
# 2222: normal   2223: forwarding refused   2224: no SFTP subsystem (Transfer must fall back to SCP)
set -euo pipefail
[ "$(uname -s)" = Darwin ] && [ -n "${CI:-}" ] || { echo "CI Macs only"; exit 1; }
PW='E2e-Passw0rd!'
for u in opsuser alpha bravo charlie delta; do
  id "$u" >/dev/null 2>&1 || sysadminctl -addUser "$u" -password "$PW" -home "/Users/$u" -shell /bin/bash 2>&1 | tail -1
  createhomedir -c -u "$u" >/dev/null 2>&1 || true
  dseditgroup -o edit -a "$u" -t user com.apple.access_ssh       # macOS "Remote Login: allow access for"
  mkdir -p "/Users/$u/logs" "/Users/$u/prod"
  printf 'export LANG=en_US.UTF-8 PS1="\\u@mac:\\W\\$ "\nexport BASH_SILENCE_DEPRECATION_WARNING=1\n' > "/Users/$u/.bash_profile"
  printf 'site=%s\nrole=production\ntls_min_version=1.3\nmax_sftp_sessions=200\n' "$(echo "$u" | tr a-z A-Z)" > "/Users/$u/prod/app.conf"
done
sed -i '' 's/tls_min_version=1.3/tls_min_version=1.2/' /Users/charlie/prod/app.conf
tail -n 4000 /var/log/install.log > /Users/opsuser/logs/install.log         # a real macOS log
for u in opsuser alpha bravo charlie delta; do chown -R "$u" "/Users/$u"; done
mkdir -p /etc/ssh/e2e && rm -f /etc/ssh/e2e/hk* && ssh-keygen -q -t ed25519 -N '' -f /etc/ssh/e2e/hk
for p in 2222 2223 2224; do
  { echo "Port $p"; echo "ListenAddress 127.0.0.1"; echo "HostKey /etc/ssh/e2e/hk"; echo "UsePAM yes"; echo "PasswordAuthentication yes"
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
