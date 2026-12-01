def transform_to_eip(worker):

    eip_data = {
        "workerId": worker["worker_id"],
        "employeeId": worker["eip_id"],
        "workerName": worker["name"],
        "fatherName": worker["father_name"],
        "trade": worker["skill"],
        "aadhaarNumber": worker["aadhaar_number"],
        "vendorDescription": worker["vendor_description"],
        "vendorName": worker["vendor_name"]
    }

    return eip_data