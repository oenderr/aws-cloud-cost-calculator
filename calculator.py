def ec2_cost(hours, hourly_price):
    """Calculate EC2 monthly cost."""
    return hours * hourly_price

def s3_cost(gb, price_per_gb):
    """Calculate S3 monthly storage cost."""
    return gb * price_per_gb

def data_transfer_cost(gb, price_per_gb):
    """Calculate data transfer cost."""
    return gb * price_per_gb

def total_cost(ec2, s3, transfer):
    """Calculate total estimated monthly cost."""
    return ec2 + s3 + transfer