import sys

def main():
    # //! AXIS4_BLOCK: no sim allowed
    print("[FATAL] PHYSICAL_AXIS_REQUIRES_HARDWARE")
    print("        Axis 4 relies on EM leakage traces which cannot be mathematically mocked.")
    sys.exit(1)

if __name__ == '__main__':
    main()
