import sqlite3
# Optional: a dictionary turning statuses into customer-friendly text,
# e.g. "awaiting-employee-review": "We're reviewing your documents"

STATUS_MESSAGES ={"awaiting-employee-review": "We're reviewing your documents",
           "draft": "Please complete your application",
           "awaiting-manager-approval":"We're doing final checks on your application",
           "awaiting-customer-action": "Please check your application for outstanding actions",
            "approved":"Your application has been approved",
            "rejected": "Your application has been rejected", 
            "inactive": "Due to a period of inactivity your application is inactive"}
def get_status(application_id):



# 1. Connect + cursor

    connection = sqlite3.connect("onboarding.db")
    cursor = connection.cursor()
# 2. SELECT status and days in status (your julianday calculation)
    #    for this application

    cursor.execute("""SELECT application_id, status, ROUND(julianday('now') - julianday(status_changed_at),1)
    AS days_in_status
    FROM applications
    WHERE application_id = ?""",(application_id,)) 
    row = cursor.fetchone()
    # 3. If no row → "Application not found", close, return

    if row is None:
        print ("Application not found")
        connection.close()
        return
 #4.Print the status (friendly text if you made the dictionary)
     #  and how many days it's been in it
       
    print (f"{STATUS_MESSAGES[row[1]]},in this status for {row [2]} days")


    # 5. SELECT requirements that are Missing or Invalid
    #    (you already have this query in submission.py)
    cursor.execute("""
        SELECT Requirement, Status, Reason
        FROM application_requirements
        WHERE Status IN ('Missing', 'Invalid')
        AND application_id = ?;
        """, (application_id,))
    issues = cursor.fetchall()


    # 6. If none → "Nothing outstanding"
    #    Else → print each one (Missing / Invalid + reason)
    if not issues:
        print ("Nothing outstanding")

    else:
        for issue in issues:
            if issue[1] == 'Missing':
                 print(f"{issue[1]}: Please upload {issue[0]}" )
            else:
                print(f"{issue[1]}: {issue[0]} was rejected because of {issue[2]}. Please upload a valid {issue[0]}")



    


    # 7. Close

    connection.close()
if __name__ == "__main__":
    # test: an application with missing docs, one with none, one that doesn't exist
    get_status(1)
    get_status(2)
    get_status(3)
    get_status(89)