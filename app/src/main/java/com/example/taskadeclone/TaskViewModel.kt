package com.example.taskadeclone

import androidx.lifecycle.ViewModel

class TaskViewModel : ViewModel() {
    val tasks = mutableListOf<Task>()
}
