from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import validates

db = SQLAlchemy()

# Think about what constraints make sense. You need a minimum of 2 table constraints and 2 model validations to earn full points of the rubric.
# Implement the table constraints.
# Implement the model validations.
# Commit your code with a meaningful commit message.

class Exercise(db.Model):
  __tablename__ = 'exercises'

  id = db.Column(db.Integer, primary_key=True)
  # Table constraint: NOT NULL and UNIQUE
  name = db.Column(db.String(100), nullable=False, unique=True)
  category = db.Column(db.String(50), nullable=False)
  equipment_needed = db.Column(db.Boolean, default=False)

  workout_exercises = db.relationship('WorkoutExercise', back_populates='exercise', cascade='all, delete-orphan')

  @validates('name')
  def validate_name(self, key, name):
    if not name or len(name.strip()) == 0:
      raise ValueError("Exercise name cannot be empty.")
    if len(name) > 100:
      raise ValueError("Exercise name cannot exceed 100 characters.")
    return name.strip()
  
  @validates('category')
  def validate_category(self, key, category):
    valid_categories = ['strength', 'cardio', 'flexibility', 'balance', 'other']
    if category and category.lower() not in valid_categories:
      raise ValueError(f"Category must be one of: {", ".join(valid_categories)}")
    return category.lower() if category else 'other'


  def __repr__(self):
    return f'<Exercise {self.id}: {self.name}>'
  
class Workout(db.Model):
  __tablename__ = 'workouts'

  id = db.Column(db.Integer, primary_key=True)
  date = db.Column(db.Date, nullable=False)
  duration_minutes = db.Column(db.Integer, nullable=False)
  notes = db.Column(db.Text)

  workout_exercises = db.relationship('WorkoutExercise', back_populates='workout', cascade='all, delete-orphan')

  @validates('duration_minutes')
  def validate_duration(self, key, duration):
    if duration is None:
      raise ValueError("Duration is required.")
    if duration < 1:
      raise ValueError("Duration must be at least 1 minute.")
    if duration > 480:
      raise ValueError("Duration cannot exceed 480 minutes (8 hours).")
    return duration
  
  @validates('notes')
  def validate_notes(self, key, notes):
    if notes and len(notes) > 500:
      raise ValueError("Notes cannot exceed 500 characters.")
    return notes

  def __repr__(self):
    return f'<Workout {self.id} on {self.date}>'
  
class WorkoutExercise(db.Model):
  __tablename__ = 'workout_exercises'

  id = db.Column(db.Integer, primary_key=True)
  workout_id = db.Column(db.Integer, db.ForeignKey('workouts.id'), nullable=False) # foregin key constraint - ensure data integrity to the workouts table
  exercise_id = db.Column(db.Integer, db.ForeignKey('exercises.id'), nullable=False)
  reps = db.Column(db.Integer)
  sets = db.Column(db.Integer)
  duration_seconds = db.Column(db.Integer)

  workout = db.relationship('Workout', back_populates='workout_exercises')
  exercise = db.relationship('Exercise', back_populates='workout_exercises')

  @validates('reps')
  def validate_reps(self, key, reps):
    if reps is not None and reps < 0:
      raise ValueError("Reps cannot be negative.")
    return reps
  
  @validates('sets')
  def validate_sets(self, key, sets):
    if sets is not None and sets < 0:
      raise ValueError("Sets cannot be negative.")
    return sets
  
  @validates('duration_seconds')
  def validate_duration_seconds(self, key, duration):
    if duration is not None and duration < 0:
      raise ValueError("Duration in seconds cannot be negative.")
    return duration

  def __repr__(self):
    return f'<WorkoutExercise {self.id}: Workout {self.workout_id} - Exercise {self.exercise_id}>'