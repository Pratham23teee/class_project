from flask import Blueprint
from app.controllers.MainController import MainController
class MainRoutes:
    def __init__(self):
        self.bp = Blueprint('main', __name__)
        self.controller = MainController()

    
    def home(self):
      self.bp.route('/home', methods=['GET', 'POST'])(
         self.controller.home
      )
      self.bp.route('/register', methods=['GET', 'POST'])
      return self.bp