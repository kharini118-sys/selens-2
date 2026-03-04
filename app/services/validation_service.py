def validate_data(data):
    if "amount" in data:
        try:
            data["amount"] = float(data["amount"].replace(",", ""))
        except:
            data["amount"] = "Invalid Format"

    return data
    