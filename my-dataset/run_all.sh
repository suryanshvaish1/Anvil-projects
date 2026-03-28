#!/bin/bash

echo "Running all tasks..."

for i in {1..10}
do
    echo "Running Task $i"
    cd task-$i
    pytest -q
    cd ..
done

echo "All tasks executed."