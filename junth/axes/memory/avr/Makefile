CC = avr-gcc
CFLAGS = -mmcu=atmega328p -O3 -flto -fstack-usage -fno-exceptions -fno-rtti
LDFLAGS = -Wl,-Map=firmware.map

all: firmware.hex

firmware.elf: watermark.o ina219.o
	$(CC) $(CFLAGS) $(LDFLAGS) -o $@ $^

firmware.hex: firmware.elf
	avr-objcopy -O ihex -R .eeprom $< $@

%.o: %.c
	$(CC) $(CFLAGS) -c $< -o $@
