def reflex(location, status):
    if status == 'Dirty':
        return 'Suck'
    return 'Right' if location == 'A' else 'Left'

def goal_agent(rooms, location):
    if all(status == 'Clean' for status in rooms.values()):
        return 'NoOp'
    if rooms[location] == 'Dirty':
        return 'Suck'
    return 'Right' if location == 'A' else 'Left'

def run(mode='goal', max_steps=10):
    rooms = {'A': 'Dirty', 'B': 'Dirty'}
    location = 'A'
    for step in range(max_steps):
        action = (reflex(location, rooms[location]) if mode == 'reflex'
                  else goal_agent(rooms, location))
        print(f'{step}: location={location}, rooms={rooms}, action={action}')
        if action == 'NoOp':
            break
        if action == 'Suck':
            rooms[location] = 'Clean'
        else:
            location = 'B' if action == 'Right' else 'A'
    return rooms

if __name__ == '__main__':
    print('SIMPLE REFLEX')
    run('reflex', 6)
    print('\nGOAL BASED')
    run('goal')
