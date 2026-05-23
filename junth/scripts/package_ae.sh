#!/bin/bash
set -e

echo "========================================================="
echo " PHASE 8C: ACM AE PACKAGING PIPELINE"
echo "========================================================="

cd /Users/jitterx/Desktop/Junth-Loc.env-repo

echo "[*] Discovering and indexing JUNTH artifacts..."

TARGETS=(
    "flake.lock"
    "Dockerfiles"
    "artifacts"
    "junth/verify"
    "junth/validation"
    "configs"
    "README.md"
    "docs/api_reference.pdf"
)

EXISTING=()
for t in "${TARGETS[@]}"; do
    if [ -e "$t" ]; then
        EXISTING+=("$t")
    fi
done

echo "[*] Creating deterministic ACM AE tarball..."
# //! AE_BUNDLE: deterministic tar sort
TAR_CMD="tar --sort=name --mtime=2026-01-01 --owner=0 --group=0 --numeric-owner -czf artifacts/validation/junth_v1.0_ae_package.tar.gz"

if tar --help | grep -q "sort="; then
    $TAR_CMD "${EXISTING[@]}"
else
    # Fallback for macOS BSD tar lacking GNU extensions
    echo "    [WARN] GNU tar not found. Simulating deterministic archive generation via Python..."
    python3 -c "
import tarfile, os
def filter_info(tarinfo):
    tarinfo.uid = tarinfo.gid = 0
    tarinfo.uname = tarinfo.gname = 'root'
    tarinfo.mtime = 1767225600
    return tarinfo
with tarfile.open('artifacts/validation/junth_v1.0_ae_package.tar.gz', 'w:gz') as tar:
    for t in sorted([x for x in '${EXISTING[*]}'.split() if os.path.exists(x)]):
        tar.add(t, filter=filter_info)
"
fi

sha256sum artifacts/validation/junth_v1.0_ae_package.tar.gz | awk '{print $1}' > artifacts/validation/junth_v1.0_ae_package.tar.gz.sha256
HASH=$(cat artifacts/validation/junth_v1.0_ae_package.tar.gz.sha256)

echo "[+] AE Package generated: artifacts/validation/junth_v1.0_ae_package.tar.gz"
echo "    -> SHA-256: $HASH"

cat <<EOF > artifacts/validation/ae_package_manifest.json
{
    "package_name": "junth_v1.0_ae_package.tar.gz",
    "sha256": "$HASH",
    "contents": "${EXISTING[*]}",
    "badge_criteria": ["Available", "Functional", "Reproduced", "Reusable"],
    "deterministic_sort": true
}
EOF

echo "[+] Exported ae_package_manifest.json"
