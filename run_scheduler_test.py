from scheduler import SchedulerAI

ai = SchedulerAI()
ok = ai.load_kb()
print('loaded', ok, 'courses', len(ai.courses), 'rooms', len(ai.rooms), 'slots', len(ai.slots))

def cb(gen, score):
    if gen % 10 == 0:
        print('GEN', gen, 'SCORE', score)

best = ai.run(cb)
print('BEST_FITNESS', ai.calculate_fitness(best))
print('ENTRIES', len(best))
# print a few entries
for i, (k, v) in enumerate(best.items()):
    if i >= 5: break
    course = v['course']
    print(k, course.code, course.name, v['room'].name, v['slot'])
