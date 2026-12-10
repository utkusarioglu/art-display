#!/usr/bin/env bash

if [ -z $(which pnpm) ]; then
  curl -fsSL https://get.pnpm.io | sh -
fi

export alias yarn=pnpm
