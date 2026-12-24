#!/bin/bash
clang++ -std=c++20 -O${O:-3} -march=native -ffast-math -w -Wno-c++11-narrowing -Ion -DFILMLER='"hepsi.hpp"' on/film.cpp -o on/film
