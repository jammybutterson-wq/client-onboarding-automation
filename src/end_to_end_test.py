from reset_db import reset_database
from submission import submit_application
from workflow import change_status
# import upload_document and change_status the same way
from documents import upload_document

# 1. Reset the database
print("Step 1: Reset the database")
reset_database()
# 2. Try to submit application 1 → Blocked
print ("Step 2: Try to submit application 1 → Blocked")
submit_application(1)

# 3. Customer uploads all 4 documents
print ("Step 3: Customer uploads all 4 documents ")
upload_document(1,'Photo ID')
upload_document(1,'Proof of Income')
upload_document(1,'Proof of Address')
upload_document(1, 'Application Form')
# 4. Submit again → Success
print( "Step 4: Customer submits again → Success")
submit_application(1)
# 5. Employee sends it back to the customer (awaiting-customer-action)
print ("Step 5:Employee sends it back to the customer (awaiting-customer-action)")
change_status(1,'awaiting-customer-action','employee')
# 6. Customer responds (awaiting-employee-review)
print ("Step 6: Customer responds (awaiting-employee-review)" \
"")
change_status(1,'awaiting-employee-review','customer')
# 7. Employee passes it to manager
print("Step 7:Employee passes it to manager")
change_status(1,'awaiting-manager-approval','employee')
# 8. Manager approves
print ("Step 8:Manager approves")
change_status(1,'approved','manager')

