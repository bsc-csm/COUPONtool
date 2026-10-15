#!/bin/bash


#
# SCRIPT CONSTANTS
#
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
INSPECTED_DIRS="COUPON_gen COUPON_mesher/ COUPON_solver/ utils/prep utils/post"

#
# HELPER METHODS
#

change_headers() {
  # Add bash headers	
  ####find . -name "*.sh" -exec "${SCRIPT_DIR}/replace_header.sh" {} bash \;

  # Add python headers
  ##find . -name "*.py" -exec "${SCRIPT_DIR}/replace_header.sh" {} python \;
  find . -type f -name "*.py" -print -exec "${SCRIPT_DIR}/replace_header.sh" {} python \;
}


#
# MAIN METHOD
#

main() {
  echo "[INFO] Updating headers..."

  for inspect_dir in ${INSPECTED_DIRS}; do
    echo "[INFO] Updating headers on ${inspect_dir}..."
    cd "${SCRIPT_DIR}/../../../${inspect_dir}" || exit 1
    change_headers
    cd "${SCRIPT_DIR}" || exit 1
    echo "[INFO] Headers updated on ${inspect_dir}"
  done

  echo "DONE"
}


#
# ENTRY POINT
#

main
