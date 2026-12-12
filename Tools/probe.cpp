#include "../Source/HurricaneParty/FloodProbe.h"
#include <charconv>
#include <iostream>
#include <sstream>
#include <string>

template<class T> bool parse(const std::string& arg, T& value) {
    const auto end = arg.data() + arg.size();
    auto result = std::from_chars(arg.data(), end, value);
    return result.ec == std::errc{} && result.ptr == end;
}

int main(int argc, char** argv) {
    std::uint32_t seed;
    int gravity;
    if (argc != 3 || !parse(argv[1], seed) || !parse(argv[2], gravity)
        || gravity < 1 || gravity > 10000) return 2;
    hp::Probe world(seed);
    std::string line;
    std::cout << std::boolalpha;
    while (std::getline(std::cin, line)) {
        std::istringstream fields(line);
        int axis, count;
        std::string a, b, extra;
        if (!(fields >> a >> b) || !parse(a, axis) || !parse(b, count) || fields >> extra || axis < -1 || axis > 1
            || count <= 0 || count > 108000 - world.tick) return 2;
        for (int i = 0; i < count; ++i) {
            world.step(axis, gravity);
            std::cout << "{\"tick\":" << world.tick << ",\"seed\":" << seed
                      << ",\"axis\":" << axis << ",\"x_um\":" << world.x
                      << ",\"z_um\":" << world.z << ",\"vz_um_tick\":" << world.velocity
                      << ",\"water_um\":" << world.water() << ",\"current_um_tick\":"
                      << world.current() << ",\"contact\":" << world.contact() << "}\n";
        }
    }
    return world.tick && std::cout ? 0 : 2;
}
