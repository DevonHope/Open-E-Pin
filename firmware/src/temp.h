/* SPDX-License-Identifier: GPL-3.0-or-later */
#ifndef EPIN_TEMP_H_
#define EPIN_TEMP_H_

/* nRF52840 die temperature. The panel's own sensor needs a bidirectional SDA
 * line, which the board doesn't wire, so the die stands in for the ambient. */
int temp_init(void);

/* Fresh reading in whole degrees C. Returns 0 or a negative errno. */
int temp_read_c(int *celsius);

#endif /* EPIN_TEMP_H_ */
