#define _GNU_SOURCE
#include <dlfcn.h>
#include <stdio.h>
#include <string.h>

int mono_assembly_has_skip_verification(void* assembly) {
    return 1;
}

int mono_assembly_is_strong_named(void* assembly) {
    return 0; // Return false so it doesn't even try to verify
}

int StrongNameSignatureVerificationEx(const char* wszFilePath, int fForceVerification, int* pfWasVerified) {
    if (pfWasVerified) {
        *pfWasVerified = 1;
    }
    return 1;
}
