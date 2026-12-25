vget_ = 0x546140; vset_ = 0x546010; width_ = 0x5E9710; sprintf_ = 0x61C369; mask_ = 0x5EEA00; blit_ = 0x5B8030; text_ = 0x5E97A0; toast_ = 0x568E30; money_ = 0x43F8A0; hud0_ = 0x4D2A90; look_ = 0x5C2840;
ctor = 0x6022C0; fill = 0x6027F0; post = 0x5C2D10; dtor = 0x602560;
SECTIONS { . = 0x7BC000; .qol : { *(.text*) *(.rodata*) } . = 0x7C0000; .qolb (NOLOAD) : { *(.bss*) *(.data*) *(COMMON) } /DISCARD/ : { *(.comment) *(.note*) *(.eh_frame*) } }
