package com.nextgen.interviewer.model;

public class DSATrackQuestion {

    private int id;
    private String title;
    private String topic;
    private String difficulty;
    private String companyTags;
    private boolean isCompleted;

    // Default constructor for parsing
    public DSATrackQuestion() {}

    // Getters and Setters
    public int getId() { return id; }
    public void setId(int id) { this.id = id; }

    public String getTitle() { return title; }
    public void setTitle(String title) { this.title = title; }

    public String getTopic() { return topic; }
    public void setTopic(String topic) { this.topic = topic; }

    public String getDifficulty() { return difficulty; }
    public void setDifficulty(String difficulty) { this.difficulty = difficulty; }

    public String getCompanyTags() { return companyTags; }
    public void setCompanyTags(String companyTags) { this.companyTags = companyTags; }

    public boolean getIsCompleted() { return isCompleted; }
    public void setIsCompleted(boolean completed) { isCompleted = completed; }
}
