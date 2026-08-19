class Repeater:
    def __init__(self):
        self.state = None
        self.fn = None

def call(delay_ms, state, function):
    rep = Repeater()
    rep.state = state
    rep.fn = function
    return rep

def stop(repeater):
    pass

def replace(repeater, function):
    repeater.fn = function

def update_state(repeater, function):
    repeater.state = function(repeater.state)
