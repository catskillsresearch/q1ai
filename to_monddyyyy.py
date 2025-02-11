from datetime import datetime

def to_monddyyyy(date_string):
    # Parse the input string to a datetime object
    date_obj = datetime.strptime(date_string, "%Y-%m-%dT%H:%M:%SZ")
    # Format the datetime object to the desired output format
    formatted_date = date_obj.strftime("%B %d, %Y")
    return formatted_date

if __name__=="__main__":
    dt = "2024-07-11T14:30:00Z"
    print(dt)
    print(to_monddyyyy(dt))
    