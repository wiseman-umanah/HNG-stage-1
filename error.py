# Define custome error
class SystemNotFound(Exception):
	def __init__(self, message="String does not exist in the system"):
		self.message = message
		super().__init__(self.message)
		
