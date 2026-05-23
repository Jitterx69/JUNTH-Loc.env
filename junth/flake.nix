{
  description = "JUNTH v1.0 — Deterministic PQC Deployment Compliance Substrate";
  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-24.05";
    flake-utils.url = "github:numtide/flake-utils";
  };
  outputs = { self, nixpkgs, flake-utils }:
    flake-utils.lib.eachDefaultSystem (system:
      let pkgs = import nixpkgs { inherit system; };
      in {
        devShells.default = pkgs.mkShell {
          buildInputs = with pkgs; [
            rustc # v1.78.0
            cargo
            python311 # v3.11.6
            go_1_22
            gcc-avr # v12.2.0
            avrdude
            cudaPackages_12_2.cudaToolkit
            vivado # Requires external overlay; document in README
          ];
          shellHook = ''
            export MASTER_SEED="0xDEADBEEF"
            export JUNTH_RUN_IDX="0"
            export PYTHONHASHSEED="0"
            export CUBLAS_WORKSPACE_CONFIG=":4096:8"
            echo "[JUNTH Phase 0] Toolchain locked. Deterministic seed propagated."
          '';
        };
      });
}
