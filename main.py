from data import *

from questions import create_default_questions

create_default_questions()

import menu
import quiz
import result
import leaderboard
import admin

# Open menu
menu.main_menu()

root.mainloop()