import sqlite3
def upload_document(application_id, requirement):
    # 1. Connect + cursor
    connection = sqlite3.connect("onboarding.db")
    cursor = connection.cursor()

    # 2. UPDATE the requirement: status = 'Awaiting-Review', reason = NULL
    # WHERE application_id = ? AND requirement = ?
    cursor.execute("""UPDATE application_requirements
        SET status = 'Awaiting-Review',
        reason = NULL
        WHERE application_id = ? AND requirement = ?
        """,(application_id, requirement))
    # 3. If rowcount == 1:
    if cursor.rowcount == 1:
        cursor.execute("""UPDATE applications
            SET reminder_count = 0
            WHERE application_id = ?""",(application_id,))
        connection.commit()
        print (f"Application {application_id}: {requirement} uploaded" )
    else:
        print (f"No such requirement for application {application_id}")
        
    connection.close()

if __name__ == '__main__':
    upload_document(1, "Photo ID")      # should upload
    upload_document(1, "photo_id")      # wrong requirement
    upload_document(99, "Photo ID")     # wrong application