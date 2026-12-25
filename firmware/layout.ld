ENTRY(reset)
SECTIONS {
  . = 0;
  .vectors : { KEEP(*(.vectors)) }
  .text : { *(.text*) }
  .rodata : { KEEP(*(.rodata*)) }
  /DISCARD/ : { *(.ARM.exidx*) *(.comment*) *(.note*) }
}
