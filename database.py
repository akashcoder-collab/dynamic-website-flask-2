import sqlalchemy
from sqlalchemy import create_engine,text
import os
from dotenv import load_dotenv
load_dotenv()

db_connection_string = os.environ["DB_CONNECTION_STRING"]
engine = create_engine(
    db_connection_string
)
def load_jobs_from_db():
    with engine.connect() as conn:
        result = conn.execute(text("select * from jobs"))
        jobs = []
        for row in result.all():
            jobs.append(dict(zip(result.keys(), row)))
        return jobs 
    

def load_job_from_db(id):
    with engine.connect() as conn:
        result = conn.execute(
            text("SELECT * FROM jobs WHERE id = :val"),
            {"val": id}
        )
        rows = result.all()
        if len(rows) == 0:
            return None
        else:
            return dict(zip(result.keys(), rows[0]))
        
def add_application_to_db(job_id, application):
    with engine.connect() as conn:

        query = text("""
        INSERT INTO applications
        (job_id, full_name, email, linkdin, education, work_expriences, resume_url)

        VALUES
        (:job_id, :full_name, :email, :linkdin,
        :education, :work_expriences, :resume_url)
        """)

        conn.execute(
            query,
            {
                "job_id": job_id,
                "full_name": application['full_name'],
                "email": application['email'],
                "linkdin": application['linkdin'],
                "education": application['education'],
                "work_expriences": application['work_expriences'],
                "resume_url": application['resume_url']
            }
        )

        conn.commit()