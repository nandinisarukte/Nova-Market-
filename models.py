from extensions import db
from flask_login import UserMixin

user_skills = db.Table('user_skills',
    db.Column('freelancer_id', db.Integer, db.ForeignKey('freelancer_profile.id'), primary_key=True),
    db.Column('skill_id', db.Integer, db.ForeignKey('skill.id'), primary_key=True)
)

user_roles = db.Table('user_roles',
    db.Column('freelancer_id', db.Integer, db.ForeignKey('freelancer_profile.id'), primary_key=True),
    db.Column('role_id', db.Integer, db.ForeignKey('role_type.id'), primary_key=True)
)

job_skills = db.Table('job_skills',
    db.Column('job_id', db.Integer, db.ForeignKey('job_post.id'), primary_key=True),
    db.Column('skill_id', db.Integer, db.ForeignKey('skill.id'), primary_key=True)
)

job_roles = db.Table('job_roles',
    db.Column('job_id', db.Integer, db.ForeignKey('job_post.id'), primary_key=True),
    db.Column('role_id', db.Integer, db.ForeignKey('role_type.id'), primary_key=True)
)

class Skill(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False, unique=True)

class RoleType(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False, unique=True)

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(20), nullable=True)
    freelancer_profile = db.relationship('FreelancerProfile', backref='user', uselist=False)
    business_profile = db.relationship('BusinessProfile', backref='user', uselist=False)

class FreelancerProfile(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    resume_text = db.Column(db.Text, nullable=True)
    skills = db.relationship('Skill', secondary=user_skills, lazy='subquery', backref=db.backref('freelancers', lazy=True))
    roles = db.relationship('RoleType', secondary=user_roles, lazy='subquery', backref=db.backref('freelancers', lazy=True))

    def get_profile_strength(self):
        score = 0
        if self.name: score += 20
        if self.resume_text: score += 40
        if self.skills: score += 20
        if self.roles: score += 20
        return score

class BusinessProfile(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    company_name = db.Column(db.String(100), nullable=False)
    industry = db.Column(db.String(100), nullable=True)
    website = db.Column(db.String(200), nullable=True)
    jobs = db.relationship('JobPost', backref='business', lazy=True)

class JobPost(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    business_profile_id = db.Column(db.Integer, db.ForeignKey('business_profile.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    skills = db.relationship('Skill', secondary=job_skills, lazy='subquery')
    roles = db.relationship('RoleType', secondary=job_roles, lazy='subquery')
