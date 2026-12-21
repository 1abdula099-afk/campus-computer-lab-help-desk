def get_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("Please enter a number greater than zero.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def get_positive_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value > 0:
                return value
            print("Please enter a number greater than zero.")
        except ValueError:
            print("Invalid input. Please enter a numeric value.")


def main():
    print("CAMPUS LAB BACKUP ESTIMATOR")
    print("---------------------------")

    number_of_files = get_positive_int("Enter the number of files: ")

    total_size_mb = 0
    file_number = 1

    while file_number <= number_of_files:
        file_size = get_positive_float(
            "Enter the size of file " + str(file_number) + " in MB: "
        )
        total_size_mb = total_size_mb + file_size
        file_number = file_number + 1

    available_storage_gb = get_positive_float("Enter available storage in GB: ")
    speed_mbps = get_positive_float("Enter backup speed in Mbps: ")

    available_storage_mb = available_storage_gb * 1024
    estimated_time_seconds = (total_size_mb * 8) / speed_mbps

    print()
    print("Total backup size: " + format(total_size_mb, ".2f") + " MB")
    print("Available storage: " + format(available_storage_mb, ".2f") + " MB")

   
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


    print("Estimated backup time: " + format(estimated_time_seconds, ".2f") + " seconds")


if __name__ == "__main__":
    main()
