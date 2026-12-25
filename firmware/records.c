/* Host-side validation exercise. A refusal must leave all four bytes alone. */
#include <stdint.h>
#include <stddef.h>

static int legacy_allows(size_t n) {
    return n <= 5;
}

static int commit(uint8_t dst[4], const uint8_t *src, size_t available, size_t n) {
    if (!src || n == 0 || n > available || n > 4) return 0;
    for (size_t i = 0; i < n; ++i) dst[i] = src[i];
    return 1;
}

int main(void) {
    const uint8_t src[8] = {1,2,3,4,5,6,7,8};
    if (!legacy_allows(5)) return 1;
    for (size_t available = 0; available <= 8; ++available) {
        for (size_t n = 0; n <= 8; ++n) {
            uint8_t dst[4] = {9,9,9,9};
            int result = commit(dst,src,available,n);
            int expected = n >= 1 && n <= 4 && available >= n;
            if (result != expected) return 2;
            for (size_t i=0; i<4; ++i) {
                if (dst[i] != ((expected && i<n) ? src[i] : 9)) return 3;
            }
        }
    }
    return 0;
}
