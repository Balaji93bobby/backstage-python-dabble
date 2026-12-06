#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

docker start backstage-cluster-control-plane >/dev/null 2>&1 || true
kubectl config use-context kind-backstage-cluster >/dev/null

set -a
source .env
set +a

export K8S_CLUSTER_URL=$(kubectl config view --minify -o jsonpath='{.clusters[0].cluster.server}')

echo "Starting Backstage against $K8S_CLUSTER_URL..."
yarn start
