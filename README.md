# AWS Cloud Cost Calculator

A simple command-line tool to estimate monthly AWS costs for learning purposes.

## Features

- Calculate estimated monthly costs for:
  - EC2 instances (based on hours and hourly rate)
  - S3 storage (based on GB storage and price per GB)
  - Data transfer (based on GB transferred and price per GB)
- Simple command-line interface
- Educational example values provided

## How to Use

1. Run the script:
   ```bash
   python main.py
   ```

2. Enter the requested information when prompted:
   - EC2: Estimated hours per month and hourly price per instance
   - S3: Storage in GB and price per GB per month
   - Data Transfer: Data transfer in GB and price per GB

3. View the estimated monthly cost breakdown.

## Example Values (for learning purposes only)

These are example values you can use for testing:

- **EC2 Instance**:
  - Hours per month: 720 (24 hours/day * 30 days)
  - Hourly price: $0.05 (example for a small instance)
  - Estimated monthly cost: $36.00

- **S3 Storage**:
  - Storage: 100 GB
  - Price per GB per month: $0.023
  - Estimated monthly cost: $2.30

- **Data Transfer**:
  - Data transfer: 50 GB
  - Price per GB: $0.09 (first 10 TB tier, simplified)
  - Estimated monthly cost: $4.50

- **Total Estimated Monthly Cost**: $42.80

## Important Notes

⚠️ **This is a simplified educational tool only**:
- Does not reflect actual AWS pricing
- Does not include taxes, regional variations, or complex pricing tiers
- Does not cover all AWS services