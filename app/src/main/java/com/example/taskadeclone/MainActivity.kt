package com.example.taskadeclone

import android.os.Bundle
import android.widget.Button
import android.widget.EditText
import androidx.appcompat.app.AppCompatActivity
import androidx.lifecycle.ViewModelProvider
import androidx.recyclerview.widget.LinearLayoutManager
import androidx.recyclerview.widget.RecyclerView

class MainActivity : AppCompatActivity() {

    private lateinit var tasksAdapter: TasksAdapter
    private lateinit var viewModel: TaskViewModel

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        viewModel = ViewModelProvider(this)[TaskViewModel::class.java]

        val recyclerView: RecyclerView = findViewById(R.id.recycler_view_tasks)
        val editTextTask: EditText = findViewById(R.id.edit_text_task)
        val buttonAdd: Button = findViewById(R.id.button_add)

        tasksAdapter = TasksAdapter(viewModel.tasks) { task, isChecked ->
            task.isCompleted = isChecked
        }

        recyclerView.adapter = tasksAdapter
        recyclerView.layoutManager = LinearLayoutManager(this)

        buttonAdd.setOnClickListener {
            val title = editTextTask.text.toString()
            if (title.isNotBlank()) {
                val newTask = Task(System.currentTimeMillis(), title)
                tasksAdapter.addTask(newTask)
                editTextTask.text.clear()
            }
        }
    }
}
