#!/bin/bash
# Real Kubernetes on an Intel Mac: kind in a small Linux VM (colima), reachable with kubectl by the SSH test user.
set -euo pipefail
sysctl kern.hv_support || true
# Prebuilt programs: Homebrew compiles these from source on Intel Macs, which takes longer than the tests.
latest() { curl -fsSLI -o /dev/null -w '%{url_effective}' "https://github.com/$1/releases/latest" | sed 's#.*/##'; }
B=/usr/local/bin; T=$(mktemp -d); sudo chown "$USER" $B
LIMA=$(latest lima-vm/lima)
curl -fsSL "https://github.com/lima-vm/lima/releases/download/$LIMA/lima-${LIMA#v}-Darwin-x86_64.tar.gz" | sudo tar xz -C /usr/local
curl -fsSL "https://github.com/lima-vm/lima/releases/download/$LIMA/lima-additional-guestagents-${LIMA#v}-Darwin-x86_64.tar.gz" | sudo tar xz -C /usr/local || true
sudo chmod 755 /usr/local /usr/local/bin /usr/local/share /usr/local/libexec 2>/dev/null || true      # the archives carry private folder modes
sudo chown "$USER" $B
curl -fsSL -o $B/colima "https://github.com/abiosoft/colima/releases/latest/download/colima-Darwin-x86_64"
curl -fsSL -o $B/kind "https://github.com/kubernetes-sigs/kind/releases/latest/download/kind-darwin-amd64"
curl -fsSL -o $B/kubectl "https://dl.k8s.io/release/$(curl -fsSL https://dl.k8s.io/release/stable.txt)/bin/darwin/amd64/kubectl"
D=$(curl -fsSL https://download.docker.com/mac/static/stable/x86_64/ | grep -oE 'docker-[0-9.]+[0-9]\.tgz' | sort -uV | tail -1)
curl -fsSL "https://download.docker.com/mac/static/stable/x86_64/$D" | tar xz -C $T && mv $T/docker/docker $B/
chmod 755 $B/colima $B/kind $B/kubectl $B/docker
colima start --cpu 4 --memory 8 --disk 20 --vm-type vz || { tail -40 ~/.colima/_lima/colima/serial*.log ~/.colima/_lima/colima/ha.stderr.log; exit 1; }
docker info | head -5
for n in 1 2; do kind create cluster --name dvsynq --wait 300s >/tmp/kind.log 2>&1 && break; tail -5 /tmp/kind.log; kind delete cluster --name dvsynq; [ $n = 1 ] || exit 1; done
sed -n '/^kubectl create namespace/,/^kubectl -n prod-demo get pods -o wide/p' tests/e2e/setup_kind.sh > /tmp/kube_objects.sh && bash -eo pipefail /tmp/kube_objects.sh
mkdir -p /home/opsuser/.kube && kind get kubeconfig --name dvsynq > /home/opsuser/.kube/config
sudo -H -u opsuser bash -lc 'kubectl get nodes'
