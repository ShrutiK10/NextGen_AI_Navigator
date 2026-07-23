package com.nextgen.interviewer.model;

import jakarta.persistence.*;

@Entity
@Table(name = "dsa_problems")
public class DsaProblem {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private String topicName;   // e.g., Arrays, Strings, Trees
    private String problemName; // e.g., Two Sum, Reverse a String
    private String difficulty;  // e.g., Easy, Medium, Hard
    private boolean isCompleted;

    public DsaProblem() {}

    public DsaProblem(String topicName, String problemName, String difficulty, boolean isCompleted) {
        this.topicName = topicName;
        this.problemName = problemName;
        this.difficulty = difficulty;
        this.isCompleted = isCompleted;
    }

    // Getters and Setters
    public Long getId() { return id; }
    public String getTopicName() { return topicName; }
    public void setTopicName(String topicName) { this.topicName = topicName; }
    public String getProblemName() { return problemName; }
    public void setProblemName(String problemName) { this.problemName = problemName; }
    public String getDifficulty() { return difficulty; }
    public void setDifficulty(String difficulty) { this.difficulty = difficulty; }
    public boolean isCompleted() { return isCompleted; }
    public void setCompleted(boolean completed) { isCompleted = completed; }
}
