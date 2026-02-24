import os

class Sandbox:

    def exists(self, path):

        return os.path.exists(path)


sandbox = Sandbox()