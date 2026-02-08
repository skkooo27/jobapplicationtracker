joblist = []
def JobType():
    title = input("Enter job title: ")
    company = input("Enter company name: ")

    job = {
        "title": title,
        "company": company,
        "status": "not applied"
    }
    try:    
        joblist.append(job)
        print("Job added successfully")
    except:
        print("Task failed")

def view_job():
    print(joblist)

JobType()
view_job()
