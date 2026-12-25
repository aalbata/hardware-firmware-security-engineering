/* An educational Cortex-M3 image. The first SRAM words form a test mailbox. */
typedef unsigned int word;
static volatile word *const log_words = (volatile word *)0x20000000u;
static const char label[] __attribute__((used)) = "COLD/07";

__attribute__((noinline)) word accept(word flags) {
    return (flags & 7u) == 7u;
}

void reset(void) {
    for (word i = 0; i < 8; ++i) {
        log_words[i] = accept(i);
    }
    log_words[8] = 0x53414645u;
    for (;;) { __asm__ volatile ("wfi"); }
}

__attribute__((used,section(".vectors")))
const word vectors[] = {0x20001000u, (word)reset};
