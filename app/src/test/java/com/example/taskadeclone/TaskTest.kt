package com.example.taskadeclone

import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Test

class TaskTest {

    @Test
    fun testTaskCreation() {
        val task = Task(1, "Test Task")
        assertEquals(1, task.id)
        assertEquals("Test Task", task.title)
        assertFalse(task.isCompleted)
    }

    @Test
    fun testTaskCompletion() {
        val task = Task(1, "Test Task")
        task.isCompleted = true
        assertEquals(true, task.isCompleted)
    }
}
