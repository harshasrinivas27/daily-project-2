# Inputs
student_id = input("Enter Student ID: ")
email = input("Enter Email: ")
password = input("Enter Password: ")
referral = input("Enter Referral Code: ")

# STUDENT ID CHECK
id_valid = (
    len(student_id) == 7 and
    student_id[0:3] == "CSE" and
    student_id[3] == "-" and
    student_id[4].isdigit() and
    student_id[5].isdigit() and
    student_id[6].isdigit()
)

#  EMAIL CHECK
email_valid = (
    "@" in email and
    "." in email and
    email[0] != "@" and
    email[-1] != "@" and
    email.endswith(".edu")
)

#PASSWORD CHECK
password_valid = (
    len(password) >= 8 and
    password[0].isupper() and
    any(c.isdigit() for c in password)
)

# REFERRAL CHECK
ref_valid = (
    len(referral) == 6 and
    referral[0:3] == "REF" and
    referral[3].isdigit() and
    referral[4].isdigit() and
    referral[5] == "@"
)

#  RESULT
if id_valid and email_valid and password_valid and ref_valid:
    print("APPROVED")
else:
    print("REJECTED")
