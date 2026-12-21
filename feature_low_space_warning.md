# Task 3 own feature: low-space warning (add on your feature branch)

In `backup_estimator.py`, find the existing `if total_size_mb <= available_storage_mb:` block inside `main()` and replace that whole `if/else` block with this version:

```python
    if total_size_mb <= available_storage_mb:
        remaining_mb = available_storage_mb - total_size_mb
        remaining_percent = (remaining_mb / available_storage_mb) * 100

        print("Backup status: The backup fits in the available storage.")
        print("Remaining storage: " + format(remaining_mb, ".2f") + " MB")

        if remaining_percent <= 10:
            print("LOW-SPACE WARNING: Less than or equal to 10% of storage will remain.")
        else:
            print("Storage level: Sufficient space will remain after the backup.")
    else:
        extra_space = total_size_mb - available_storage_mb
        print("Backup status: The backup does not fit.")
        print("Additional space required: " + format(extra_space, ".2f") + " MB")
```

Explain in your report that this feature calculates the unused storage and warns staff when 10% or less would remain. Test the warning with a case that uses at least 90% of the available storage.
