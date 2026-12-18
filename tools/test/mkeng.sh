#!/bin/sh
# Build the node engine for tests from the repo
(cat /home/claude/helmfall/js/engine.js; echo; echo 'module.exports=HELMFALL;') > /home/claude/m/eng_mage.js
