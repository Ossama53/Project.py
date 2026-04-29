# Project.py
Code Summary: Protocol Decoder
This code is a 16-bit data parser that converts a Hexadecimal input into a detailed match report. It works through three main steps:
1.	Bit Splitting: It breaks down the 16-bit number into specific segments (bits). Each segment represents a different piece of information (Teams, Tournament, Stadium, Status, and Referee).
2.	Bitwise Decoding: It uses Shifting and Masking to "read" the value of each segment.
• Example: Bits 0-4 are reserved for Team A, while Bit 15 is reserved for the Referee type.
3.	Human-Readable Translation: It takes those raw binary values and matches them with their corresponding names (e.g., converting 0b00000 to "Hilal") using conditional logic.
In short: It is a tool that takes a "compressed" code (Hex) and "unpacks" it into a full English description of a football
