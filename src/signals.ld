ctor = 0x6022C0; fill = 0x6027F0; post = 0x5C2D10; dtor = 0x602560; hornof = 0x5432E0; play3d = 0x5FCC60; keyheld = 0x52F7D0;
SECTIONS { . = 0x6268fe; .a : { *(.text.asm) *(.text*) } . = 0x66a2d0; .r : { *(.rodata*) } /DISCARD/ : { *(.comment) *(.note*) *(.eh_frame*) } }
