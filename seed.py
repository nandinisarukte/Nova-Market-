from app import create_app
from extensions import db
from models import User, FreelancerProfile, BusinessProfile, Skill, RoleType, JobPost
from werkzeug.security import generate_password_hash

app = create_app()

with app.app_context():
    db.drop_all()
    db.create_all()

    # Prepopulate Skills & Roles
    s_python = Skill(name='Python')
    s_react = Skill(name='React')
    s_css = Skill(name='CSS')
    r_backend = RoleType(name='Backend Dev')
    r_frontend = RoleType(name='Frontend Engineer')
    
    db.session.add_all([s_python, s_react, s_css, r_backend, r_frontend])
    db.session.commit()

    # Create dummy Business
    b_user = User(email="business@novamarket.com", password=generate_password_hash("password", method='pbkdf2:sha256'), role="business")
    db.session.add(b_user)
    db.session.commit()
    
    b_prof = BusinessProfile(user_id=b_user.id, company_name="TechCorp Solutions", industry="Software", website="https://example.com")
    db.session.add(b_prof)
    db.session.commit()

    # Create dummy Freelancer
    f_user = User(email="freelancer@novamarket.com", password=generate_password_hash("password", method='pbkdf2:sha256'), role="freelancer")
    db.session.add(f_user)
    db.session.commit()
    
    f_prof = FreelancerProfile(user_id=f_user.id, name="Alice WebDev", resume_text="5 years experience in building web apps. Expert in Python and React environments.")
    f_prof.skills.extend([s_python, s_react])
    f_prof.roles.append(r_backend)
    db.session.add(f_prof)
    db.session.commit()

    # Create Job Post that exactly matches Freelancer (100%)
    job1 = JobPost(business_profile_id=b_prof.id, title="Backend Python Engineer Needed", description="Looking for a Python dev with React knowledge to help scale our microservices.")
    job1.skills.extend([s_python, s_react])
    job1.roles.append(r_backend)
    
    # Create Job Post that does not match (0%)
    job2 = JobPost(business_profile_id=b_prof.id, title="UI/UX CSS Specialist", description="Looking for a purely frontend CSS animation expert.")
    job2.skills.append(s_css)
    job2.roles.append(r_frontend)
    
    db.session.add_all([job1, job2])
    db.session.commit()

    print("NOVAMARKET DB Seeded.")
    print("Test Accounts: business@novamarket.com / password | freelancer@novamarket.com / password")
