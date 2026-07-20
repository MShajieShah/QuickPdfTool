from app.services.cleanup import cleanup_old_jobs


def main() -> None:
    removed = cleanup_old_jobs()
    print(f"Removed {removed} expired temporary job directories.")


if __name__ == "__main__":
    main()
