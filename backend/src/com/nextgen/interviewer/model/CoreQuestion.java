package com.nextgen.interviewer.model;

public class CoreQuestion {
    private int id;
    private String question;
    private String askedIn;

    public CoreQuestion(int id, String question, String askedIn) {
        this.id = id;
        this.question = question;
        this.askedIn = askedIn;
    }

    public String getQuestion() { return question; }
    public String getAskedIn() { return askedIn; }
}
