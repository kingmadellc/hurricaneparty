#pragma once
#include <cstdint>

namespace hp {
// micrometres, ticks at 120 Hz. The CLI limits a session to 108000 ticks.
struct Probe {
    std::int64_t x = 0, z = 1000000, velocity = 0;
    int tick = 0;
    std::uint32_t seed;
    explicit Probe(std::uint32_t value) : seed(value) {}
    int water() const { return tick * 1000; }
    int current() const { return 500 + static_cast<int>(seed % 501); }
    bool contact() const { return z == water(); }

    void step(int axis, int gravity) {
        ++tick;
        velocity -= gravity;
        z += velocity;
        if (z <= water()) {
            z = water();
            velocity = 0;
        }
        x += axis * 1000 + (contact() ? current() : 0);
    }
};
}
