#!/usr/bin/env python3

"""
Bank Transaction Risk Checker

Purpose:
    Performs basic business-rule validation on a banking transaction
    and determines whether it should be APPROVED, REVIEWED, or DECLINED.
"""

import sys


# Business thresholds
HIGH_VALUE_THRESHOLD = 100000
HIGH_RISK_SCORE = 70
REVIEW_RISK_SCORE = 40


def calculate_risk_score(transaction):
    """Calculate risk score based on banking business rules."""

    risk_score = 0

    # Rule 1: High-value transaction
    if transaction["amount"] > HIGH_VALUE_THRESHOLD:
        risk_score += 30
        print("Rule triggered: High-value transaction")

    # Rule 2: Transaction from an unusual location
    if transaction["location"] != transaction["customer_home_location"]:
        risk_score += 25
        print("Rule triggered: Unusual transaction location")

    # Rule 3: Large number of transactions in a short period
    if transaction["transactions_last_hour"] > 5:
        risk_score += 20
        print("Rule triggered: High transaction frequency")

    # Rule 4: New beneficiary
    if transaction["new_beneficiary"]:
        risk_score += 15
        print("Rule triggered: New beneficiary")

    # Rule 5: Account age
    if transaction["account_age_days"] < 30:
        risk_score += 15
        print("Rule triggered: New bank account")

    return risk_score


def evaluate_transaction(transaction):
    """Evaluate transaction and return business decision."""

    print("\nProcessing transaction...")
    print(f"Customer ID : {transaction['customer_id']}")
    print(f"Amount      : ₹{transaction['amount']:,}")

    risk_score = calculate_risk_score(transaction)

    print(f"\nRisk Score  : {risk_score}")

    if risk_score >= HIGH_RISK_SCORE:
        decision = "DECLINED"
        exit_code = 1
    elif risk_score >= REVIEW_RISK_SCORE:
        decision = "REVIEW"
        exit_code = 0
    else:
        decision = "APPROVED"
        exit_code = 0

    print(f"Decision    : {decision}")

    return exit_code


def main():
    # Sample banking transaction
    transaction = {
        "customer_id": "CUST10045",
        "amount": 150000,
        "location": "Mumbai",
        "customer_home_location": "Pune",
        "transactions_last_hour": 7,
        "new_beneficiary": True,
        "account_age_days": 120,
    }

    exit_code = evaluate_transaction(transaction)

    print("\nTransaction processing completed.")

    sys.exit(exit_code)


if __name__ == "__main__":
    main()
