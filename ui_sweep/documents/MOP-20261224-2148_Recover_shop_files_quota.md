# Recover shop-files quota

| Field | Value |
|---|---|
| MOP ID | MOP-20261224-2148 |
| Date | 2026-12-24 21:48 |
| Author | DVSynq Agents |
| Environment | ALPHA PROD - london-cluster2 / london-shop-52 |

## Procedure

### Step 1: Check quota

```bash
kubectl --context london-cluster2 -n london-shop-52 exec shop-files-0 -- df -h /data/ftp
```

### Step 2: Restart pod

```bash
kubectl --context london-cluster2 -n london-shop-52 delete pod shop-files-0
```
