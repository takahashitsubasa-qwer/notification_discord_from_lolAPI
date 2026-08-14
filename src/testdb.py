from database import *

createdb()

postdb("garen",False)

db = getdb()
print(db)