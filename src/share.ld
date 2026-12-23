ctor = 0x6022C0; fill = 0x6027F0; post = 0x5C2D10; dtor = 0x602560;
slot_ = 0x441AB0; info_ = 0x441D40; save_ = 0x4D9020; kill_ = 0x446670; load_ = 0x4D8A80; region_ = 0x5E4AD0; deal_ = 0x421B10;
SECTIONS { . = 0x66A300; .a : { *(.text*) *(.rodata*) } /DISCARD/ : { *(.comment) *(.note*) *(.eh_frame*) } }
