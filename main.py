import calculator

def main():
    print("=== AWS Simple Monthly Cost Calculator ===")
    print("This tool provides simplified estimates for learning purposes.")
    print("Prices are not official AWS pricing.\n")

    # EC2
    print("EC2 Instance:")
    try:
        hours = float(input("Enter estimated hours per month: "))
        hourly_price = float(input("Enter hourly price per instance (USD): "))
    except ValueError:
        print("Invalid input. Please enter numeric values.")
        return

    # S3
    print("\nS3 Storage:")
    try:
        s3_gb = float(input("Enter storage in GB: "))
        s3_price_per_gb = float(input("Enter price per GB per month (USD): "))
    except ValueError:
        print("Invalid input. Please enter numeric values.")
        return

    # Data Transfer
    print("\nData Transfer:")
    try:
        transfer_gb = float(input("Enter data transfer in GB: "))
        transfer_price_per_gb = float(input("Enter price per GB (USD): "))
    except ValueError:
        print("Invalid input. Please enter numeric values.")
        return

    # Calculations
    ec2 = calculator.ec2_cost(hours, hourly_price)
    s3 = calculator.s3_cost(s3_gb, s3_price_per_gb)
    transfer = calculator.data_transfer_cost(transfer_gb, transfer_price_per_gb)
    total = calculator.total_cost(ec2, s3, transfer)

    # Output
    print("\n=== Estimated Monthly Cost ===")
    print(f"EC2: ${ec2:.2f}")
    print(f"S3: ${s3:.2f}")
    print(f"Data Transfer: ${transfer:.2f}")
    print(f"Total: ${total:.2f}")
    print("\nNote: These are simplified estimates. Actual AWS costs may vary.")

if __name__ == "__main__":
    main()