package com.nextgen.interviewer.model;

public class CompanyQuestion {
    private Long id;
    private String companyName;
    private String questionTitle;
    private String difficulty;
    private String topic;          // Nayi field jo pehle nahi thi
    private String interviewPattern;

    // Getters and Setters
    public Long getId() { return id; }
    public void setId(Long id) { this.id = id; }

    public String getCompanyName() { return companyName; }
    public void setCompanyName(String companyName) { this.companyName = companyName; }

    public String getQuestionTitle() { return questionTitle; }
    public void setQuestionTitle(String questionTitle) { this.questionTitle = questionTitle; }

    public String getDifficulty() { return difficulty; }
    public void setDifficulty(String difficulty) { this.difficulty = difficulty; }

    public String getTopic() { return topic; }
    public void setTopic(String topic) { this.topic = topic; }

    public String getInterviewPattern() { return interviewPattern; }
    public void setInterviewPattern(String interviewPattern) { this.interviewPattern = interviewPattern; }
}