SECTIONS { . = 0x4e4d40; .a : { *(.text.asm) } . = 0x4e9677; .b : { *(.text*) *(.rodata*) } /DISCARD/ : { *(.comment) *(.note*) *(.eh_frame*) } }
