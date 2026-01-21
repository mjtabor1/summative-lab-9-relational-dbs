from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import validates

db = SQLAlchemy()

# A WorkoutExercise belongs to a Workout
# A WorkoutExercise belongs to an Exercise
# A Workout has many WorkoutExercises
# An Exercise has many WorkoutExercises
# A Workout has many Exercises through WorkoutExercises
# An Exercise has many Workouts through WorkoutExercises
# Commit your code with a meaningful commit message.

class Exercise(db.Model):
  __tablename__ = 'exercises'

  id = db.Column(db.Integer, primary_key=True)
  name = db.Column(db.String(100))
  category = db.Column(db.String(50))
  equipment_needed = db.Column(db.Boolean, default=False)

  workout_exercises = db.relationship('WorkoutExercise', back_populates='exercise', cascade='all, delete-orphan')


  def __repr__(self):
    return f'<Exercise {self.id}: {self.name}>'
  
class Workout(db.Model):
  __tablename__ = 'workouts'

  id = db.Column(db.Integer, primary_key=True)
  date = db.Column(db.Date)
  duration_minutes = db.Column(db.Integer)
  notes = db.Column(db.Text)

  workout_exercises = db.relationship('WorkoutExercise', back_populates='workout', cascade='all, delete-orphan')

  def __repr__(self):
    return f'<Workout {self.id} on {self.date}>'
  
class WorkoutExercise(db.Model):
  __tablename__ = 'workout_exercises'

  id = db.Column(db.Integer, primary_key=True)
  workout_id = db.Column(db.Integer, db.ForeignKey('workouts.id')) # foregin key constraint - ensure data integrity to the workouts table
  exercise_id = db.Column(db.Integer, db.ForeignKey('exercises.id'))
  reps = db.Column(db.Integer)
  sets = db.Column(db.Integer)
  duration_seconds = db.Column(db.Integer)

  workout = db.relationship('Workout', back_populates='workout_exercises')
  exercise = db.relationship('Exercise', back_populates='workout_exercises')

  def __repr__(self):
    return f'<WorkoutExercise {self.id}: Workout {self.workout_id} - Exercise {self.exercise_id}>'