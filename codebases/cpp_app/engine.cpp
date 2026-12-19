#include "engine.h"
#include "util.h"

void Engine::step() {
    double m = mean(state);
    state.data.push_back(m);
}
