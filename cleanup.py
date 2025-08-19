import os
import glob


def cleanup_extracted_files():
    """
    Removes all files matching the pattern 'extracted_*.bin' in the current directory
    """
    try:
        # Find all files matching the pattern
        pattern = "./extracted_*.bin"
        files = glob.glob(pattern)

        # Remove each file
        for file in files:
            try:
                os.remove(file)
                print(f"Removed: {file}")
            except OSError as e:
                print(f"Error removing {file}: {e}")

        print(f"\nTotal files removed: {len(files)}")

    except Exception as e:
        print(f"Error during cleanup: {e}")


if __name__ == "__main__":
    cleanup_extracted_files()