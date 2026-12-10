#!/usr/bin/env python3


print("LOADING STATUS: Loading programs...")
missing: bool = False
try:
    import pandas
    import numpy
    import matplotlib
    import matplotlib.pyplot as plt
except ModuleNotFoundError as e:
    print(f"[ERROR] Missing module: {e}")
    missing = True

if __name__ == "__main__":
    if (missing):
        print("To install the missing modules, run 'pip install -r",
              "requirements.txt' or 'poetry install'")
        exit(1)
    try:
        print("\nChecking dependencies:")
        print(f"[OK] {pandas.__name__} ({pandas.__version__})",
              "- Data manipulation ready")
        print(f"[OK] {numpy.__name__} ({numpy.__version__})",
              "- Numerical computation ready")
        print(f"[OK] {matplotlib.__name__} ({matplotlib.__version__})",
              "- Visualization ready")

        print("pip vs Poetry: requirements.txt declares what to install;",
              "pip resolves it at install time. pyproject.toml declares the",
              "same constraints, and Poetry pins the resolved versions in",
              "poetry.lock so every install is identical.")

        print("Analyzing Matrix data...")
        print("Processing 50 data points")
        matData: list[int] = numpy.random.randint(0, 11, size=50).tolist()

        print("Generating visualization...")
        dataSeries: pandas.Series = pandas.Series(matData)
        plt.plot(dataSeries)

        print("\nAnalysis complete!")
        print("Results saved to: matrix_analysis.png")
        plt.savefig("matrix_analysis.png")
        plt.show()
    except KeyboardInterrupt:
        print("Keyboard interruption detected, shutting down...")
        exit(1)
    except Exception as e:
        print(f"Unexpected Exception detected: {e}")
        exit(1)
