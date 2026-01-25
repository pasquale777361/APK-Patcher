package com.example.taskadeclone

data class Task(
    val id: Long,
    val title: String,
    var isCompleted: Boolean = false
)
