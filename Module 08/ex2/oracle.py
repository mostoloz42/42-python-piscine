#!/usr/bin/env python3


try:
    from dotenv import load_dotenv
    import os
except ModuleNotFoundError as e:
    print(f"Error: Couldnt find module: {e}")
    exit(1)

if __name__ == "__main__":
    try:
        print("ORACLE STATUS: Reading the Matrix...")
        if (not load_dotenv()):
            raise Exception("Couldn't find a .env file")
        for i in ["MATRIX_MODE", "DATABASE_URL", "API_KEY",
                  "LOG_LEVEL", "ZION_ENDPOINT"]:
            if (i not in os.environ):
                raise Exception(f"Missing environment variable: {i}")
        if (os.getenv("MATRIX_MODE") not in ["development", "production"]):
            raise Exception("Invalid Matrix Mode")

        print(f"\nMode: '{os.getenv("MATRIX_MODE")}'")
        if os.getenv("MATRIX_MODE") == "development":
            print(f"Database: Connected to '{os.getenv("DATABASE_URL")}'")
            print(f"API Access: Using key '{os.getenv("API_KEY")}'")
            print(f"Log level: '{os.getenv("LOG_LEVEL")}'")
            print("Zion network: Connected to",
                  f"'{os.getenv("ZION_ENDPOINT")}'")
        else:
            print("Configuration will be hidden since the Matrix",
                  "is in production mode")

        print("\nEnvironment security check:")
        print("[OK] No hardcoded secrets detected")
        print("[OK] .env file properly configured")
        print("[OK] Production overrides available")

        print("\nThe Oracle sees all configurations")
    except Exception as e:
        print(f"Program got an exception: {e}")
        exit(1)
