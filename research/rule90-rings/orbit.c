/* Rule 90 on a ring of N cells (1 <= N <= 64): exact orbit of a starting state, by brute force.
 *
 * Rule 90: each cell becomes the XOR of its two neighbours. A ring of N <= 64 cells fits in one
 * 64-bit word, so one step is two rotations and an XOR.
 *
 * For each N, prints: N, transient (steps before the orbit enters its cycle), cycle length.
 * Start state: a single live cell (argument "single"), or a pseudo-random state from a seed.
 *
 * Uses Brent's cycle-finding algorithm, which needs no memory of past states and returns the exact
 * cycle length (lambda) and the exact transient (mu). No theory is assumed anywhere in this file:
 * these are the numbers the theory gets checked against.
 *
 * Build: gcc -O2 -o orbit orbit.c      Run: ./orbit single   or   ./orbit 12345
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int N;
static uint64_t MASK;

static uint64_t rotl(uint64_t s) { return ((s << 1) | (s >> (N - 1))) & MASK; }
static uint64_t rotr(uint64_t s) { return ((s >> 1) | (s << (N - 1))) & MASK; }
static uint64_t step(uint64_t s) { return N == 1 ? 0 : (rotl(s) ^ rotr(s)); } /* N=1: a cell is its own two neighbours */

static uint64_t splitmix(uint64_t *x) {
    uint64_t z = (*x += 0x9E3779B97F4A7C15ULL);
    z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL;
    z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL;
    return z ^ (z >> 31);
}

int main(int argc, char **argv) {
    int single = argc < 2 || strcmp(argv[1], "single") == 0;
    uint64_t seed = single ? 0 : strtoull(argv[1], 0, 10);
    for (N = 1; N <= 64; N++) {
        MASK = N == 64 ? ~0ULL : ((1ULL << N) - 1);
        uint64_t x0 = single ? 1ULL : (splitmix(&seed) & MASK);

        /* Brent: find lambda (cycle length). */
        uint64_t power = 1, lam = 1, tortoise = x0, hare = step(x0);
        while (tortoise != hare) {
            if (power == lam) { tortoise = hare; power <<= 1; lam = 0; }
            hare = step(hare);
            lam++;
        }
        /* Find mu (transient): hare starts lambda steps ahead, both advance until they meet. */
        uint64_t mu = 0;
        tortoise = hare = x0;
        for (uint64_t i = 0; i < lam; i++) hare = step(hare);
        while (tortoise != hare) { tortoise = step(tortoise); hare = step(hare); mu++; }

        printf("%d %llu %llu\n", N, (unsigned long long)mu, (unsigned long long)lam);
        fflush(stdout);
    }
    return 0;
}
